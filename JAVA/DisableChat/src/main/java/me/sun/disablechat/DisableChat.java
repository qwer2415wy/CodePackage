package me.sun.disablechat;

import com.comphenix.protocol.PacketType;
import com.comphenix.protocol.ProtocolLibrary;
import com.comphenix.protocol.ProtocolManager;
import com.comphenix.protocol.events.ListenerPriority;
import com.comphenix.protocol.events.PacketAdapter;
import com.comphenix.protocol.events.PacketContainer;
import com.comphenix.protocol.events.PacketEvent;
import org.bukkit.entity.Player;
import org.bukkit.plugin.java.JavaPlugin;

public final class DisableChat extends JavaPlugin {

    @Override
    public void onEnable() {
        // Plugin startup logic
        ProtocolManager manager = ProtocolLibrary.getProtocolManager();


        manager.addPacketListener(new PacketAdapter(this, PacketType.Play.Server.SYSTEM_CHAT) {
            @Override
            public void onPacketSending(PacketEvent event) {

                PacketContainer packet = event.getPacket();
                Player player = event.getPlayer();

                String Content = packet.getStrings().read(0);
                boolean Overlay = packet.getBooleans().read(0);

                System.out.println(Content);

            }
        });

    }
}
