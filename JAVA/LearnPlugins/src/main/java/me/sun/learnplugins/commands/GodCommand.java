package me.sun.learnplugins.commands;

import org.bukkit.ChatColor;
import org.bukkit.command.Command;
import org.bukkit.command.CommandExecutor;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.jetbrains.annotations.NotNull;

public class GodCommand implements CommandExecutor {

    @Override
    public boolean onCommand(@NotNull CommandSender sender, @NotNull Command command, @NotNull String label, @NotNull String[] args) {

        if (sender instanceof Player p){
            if (p.isInvulnerable()){
                p.setInvulnerable(false);
                p.sendMessage(ChatColor.YELLOW + "無敵模式" + ChatColor.RED + "Off");
            }else{
                p.setInvulnerable(true);
                p.sendMessage(ChatColor.YELLOW + "無敵模式" + ChatColor.GREEN + "On");
            }
        }








        return true;
    }
}
