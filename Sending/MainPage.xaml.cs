using System.Diagnostics;
using System.Runtime.CompilerServices;
using static System.Runtime.InteropServices.JavaScript.JSType;

namespace PatronReciclabes
{
    public partial class MainPage : ContentPage
    {
        /// <summary>
        /// Variables de control temporales
        /// </summary>
        private string texto,error_msg,source_cam,process_list;
        private string path,chat;

        private bool process_running;

        private float no_Frames;
        private DateTime current;
        /// <summary>
        /// Variable del proceso
        /// </summary>
        private Process process;

        private ImageSource memoria;

        public string Texto
        {
            get
            {
                return texto;
            }
            set
            {
                texto = value;
                OnPropertyChanged(nameof(Texto));
            }
        }

        public string Error
        {
            get
            {
                return error_msg;
            }
            set
            {
                error_msg = value;
                OnPropertyChanged(nameof(Error));
            }
        }

        public string Source_cam
        {
            get
            {
                return source_cam;
            }
            set
            {
                source_cam = value;
                OnPropertyChanged(nameof(Source_cam));
            }
        }

        public string Process_list
        {
            get
            {
                return process_list;
            }
            set
            {
                process_list = value;
                OnPropertyChanged(nameof(Process_list));
            }
        }

        public bool can_Stop
        {
            get
            {
                return process_running;
            }
        }

        public bool can_Init
        {
            get
            {
                return !process_running;
            }
        }

        public string Chat
        {
            get
            {
                return chat;
            }
            set
            {
                chat = value;
                OnPropertyChanged(nameof(Chat));
            }
        }

        public MainPage()
        {
            path = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "Python");
            InitializeComponent();
            Texto = "";
            Error = "No error yet";
            process = new Process();

            process.StartInfo.UseShellExecute = false;
            process.StartInfo.CreateNoWindow = true;

            process.StartInfo.RedirectStandardOutput = true;
            process.StartInfo.RedirectStandardError = true;
            process.StartInfo.RedirectStandardInput = true;

            process.OutputDataReceived += set_string_Output;
            process.ErrorDataReceived += set_string_Error;

            process.StartInfo.FileName = "python.exe";
            process.StartInfo.Arguments = $"-u {path}\\openCV.py";

            //camara.PropertyChanged += Camara_PropertyChanged;
            process_running = false;
            OnPropertyChanged(nameof(can_Init));
            OnPropertyChanged(nameof(can_Stop));
            no_Frames = 0;
            Chat = "Just chatting bro!!";
        }
        /// <summary>
        /// Funcion que inicia el proceso de la camara y redirige las entradas y salidas a el programa principal
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private void read_Camera(object sender, EventArgs e)
        {
            process.Start();
            process.BeginOutputReadLine();
            process.BeginErrorReadLine();
            
            process_running = true;
            OnPropertyChanged(nameof(can_Init));
            OnPropertyChanged(nameof(can_Stop));

            return_Process();
        }
        /**
         * 
         * Funcion que retorna los ID's de los procesos actualmente en ejecucion
         * **/
        private void return_Process()
        {
            Process_list = $"Main Process: {Thread.CurrentThread.ManagedThreadId}\n" +
                $"Second Process: {process.Id}";
        }
        /// <summary>
        /// Funcion que detiene la camara y deja de escuchar la entrada y salidad de el subproceso
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private void stop_Camara(object sender , EventArgs e)
        {

                process.StandardInput.WriteLine("n");
                process_running = false;
                OnPropertyChanged(nameof(can_Init));
                OnPropertyChanged(nameof(can_Stop));
                return_Process();

                process.CancelErrorRead();
                process.CancelOutputRead();
            
        }
        /// <summary>
        /// Funcion encargada de procesar la salida del subproceso
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private async void set_string_Output(object sender, DataReceivedEventArgs e)
        {
            if (e.Data != null)
            {
                
                if (e.Data == "w")
                {
                    Debug.WriteLine("Funciona we");
                    return;
                }
                else
                {
                    FileStream file;
                    try { file = new FileStream(e.Data, FileMode.Open); }
                    catch { return; }

                    byte[] data_byte = new byte[file.Length];
                    await file.ReadAsync(data_byte, 0, (int)file.Length);

                    file.Close();
                    memoria = ImageSource.FromStream(() =>
                    {
                        return new MemoryStream(data_byte);
                    });

                    MainThread.InvokeOnMainThreadAsync(change_Image);
                    
                    process.StandardInput.WriteLine($"r #sat {(int) sat.Value}");
                    
                }
                
                
            }
        }
        /// <summary>
        /// Funcion encargada de actualizar y renderizar la imagen y la interaz de usuario
        /// </summary>
        private void change_Image()
        {
            camara.Source = this.memoria;
            //Texto = no_Frames.ToString();
            no_Frames++;
            DateTime aux = DateTime.Now;
            TimeSpan delta_t = aux - current;
            current = aux;
            float FPS = 1 /(float) (delta_t.TotalMilliseconds * 1e-3) ;
            Texto = $"FPS: {FPS.ToString("f1")}";
            
            return;
            
        }
        /// <summary>
        /// Funcion encargada de procesar la informacion de la salida de errore del subproceso
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private void set_string_Error(object sender, DataReceivedEventArgs e)
        {
            if (e.Data != null)
            {
                
                this.Error = e.Data;
            }
        }
    }

}
    