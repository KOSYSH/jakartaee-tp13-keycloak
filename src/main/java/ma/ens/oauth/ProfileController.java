package ma.ens.oauth;

import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.core.oidc.user.OidcUser;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class ProfileController {
    @GetMapping("/")
    String home() {
        return "index";
    }

    @GetMapping("/profile")
    String profile(@AuthenticationPrincipal OidcUser user, Model model) {
        String name = user.getFullName();
        model.addAttribute("name", name == null || name.isBlank() ? user.getPreferredUsername() : name);
        model.addAttribute("email", user.getEmail());
        model.addAttribute("username", user.getPreferredUsername());
        model.addAttribute("picture", user.getPicture());
        return "profile";
    }
}
