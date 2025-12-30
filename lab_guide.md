# Guida rapida: allestire un laboratorio isolato (per test locali)

Questa guida elenca passi minimali per analizzare o testare file in modo sicuro su una macchina isolata.

1. Usare una macchina virtuale (VM) o container separato. Consigliati: VirtualBox, VMware, QEMU, o un container Docker con rete isolata.
2. Creare snapshot/checkpoint della VM prima di ogni test, in modo da poter ripristinare lo stato.
3. Disabilitare condivisioni di cartelle e clipboard tra host e VM.
4. Isolare la rete: usare una rete NAT o disconnettere la VM dalla rete host. Se necessario fare analisi di rete, usare una rete bridged verso un'interfaccia di cattura (es. con Wireshark) o un laboratorio controllato.
5. Strumenti utili:
   - Wireshark / tcpdump per cattura pacchetti
   - Sysinternals (Process Explorer, Autoruns) su Windows VM
   - strace / lsof su Linux
   - strumenti di sandboxing e analisi automatica (Cuckoo Sandbox, Any.Run)
6. Non usare account con privilegi elevati; creare un utente non amministratore per i test.
7. Logging e hash: mantieni hash e log dei file testati per tracciabilità.

Questa guida è un punto di partenza; per analisi avanzate considera soluzioni professionali e linee guida aziendali.
