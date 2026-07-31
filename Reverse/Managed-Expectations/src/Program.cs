using System;
using System.Linq;
using System.Resources;
using System.Text;

namespace ManagedExpectations
{
    internal static class Resources
    {
        private static readonly ResourceManager Manager =
            new ResourceManager("ManagedExpectations.Resources", typeof(Resources).Assembly);

        internal static string SeedMaterial
        {
            get { return Manager.GetString("SeedMaterial"); }
        }

        internal static string LicenseTable
        {
            get { return Manager.GetString("LicenseTable"); }
        }
    }

    internal static class Program
    {
        private static void Main()
        {
            Console.WriteLine("Managed Expectations - license validator");
            Console.Write("Enter your license key: ");

            string input = Console.ReadLine();
            if (input == null)
            {
                input = string.Empty;
            }

            Console.WriteLine(Validate(input) ? "[+] Key accepted." : "[-] Invalid key.");
        }

        private static bool Validate(string input)
        {
            string seed = Encoding.ASCII.GetString(Convert.FromBase64String(Resources.SeedMaterial));
            byte[] target = Convert.FromBase64String(Resources.LicenseTable).Reverse().ToArray();

            if (input.Length != target.Length)
            {
                return false;
            }

            byte[] enc = new byte[input.Length];
            for (int i = 0; i < input.Length; i++)
            {
                enc[i] = (byte)(input[i] ^ seed[i % seed.Length] ^ (byte)((i * 7) & 0xFF));
            }

            return enc.SequenceEqual(target);
        }
    }
}
