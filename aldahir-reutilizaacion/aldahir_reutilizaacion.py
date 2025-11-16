using System;

class Vehiculo
{
    public virtual void Encender()
    {
        Console.WriteLine("El vehículo se está encendiendo...");
    }
}

class Auto : Vehiculo
{
    public override void Encender()
    {
        Console.WriteLine("El auto enciende: Motor encendido.");
    }
}

class Moto : Vehiculo
{
    public override void Encender()
    {
        Console.WriteLine("La moto enciende: Arranque activado.");
    }
}

class Program
{
    static void Main()
    {
        Vehiculo v;

        v = new Auto();
        v.Encender();   

        v = new Moto();
        v.Encender();   
    }
}

